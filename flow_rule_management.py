from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet
from pox.lib.packet.ipv4 import ipv4
import time

log = core.getLogger()

flow_stats = {}

def _handle_PacketIn(event):
    packet = event.parsed
    if not packet.parsed:
        return

    # ✅ Filter only IPv4 traffic
    ip = packet.find('ipv4')
    if not ip:
        return

    src = str(packet.src)
    dst = str(packet.dst)
    dpid = event.connection.dpid

    key = (dpid, src, dst)
    now = time.time()

    # Track flow activity
    if key in flow_stats:
        flow_stats[key]['count'] += 1
        flow_stats[key]['last_seen'] = now
    else:
        flow_stats[key] = {'count': 1, 'last_seen': now}

    flow_info = flow_stats[key]
    count = flow_info['count']

    # ✅ Adaptive timeout formula (better than fixed)
    idle_timeout = min(60, 2 * count)   # grows with traffic
    hard_timeout = 120

    # ✅ DoS / heavy traffic detection
    if count > 20:
        log.warning(f"⚠️ High traffic detected: {src} -> {dst} | count={count}")
        idle_timeout = 60  # keep flow longer for heavy traffic

    # Install flow
    msg = of.ofp_flow_mod()
    msg.match.dl_src = packet.src
    msg.match.dl_dst = packet.dst
    msg.idle_timeout = idle_timeout
    msg.hard_timeout = hard_timeout
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

    event.connection.send(msg)

    # Forward packet
    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
    event.connection.send(msg)

    log.info(f"Flow {src}->{dst} | count={count} | idle={idle_timeout}")


def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("🔥 Advanced Flow Timeout Manager running...")