
## `host_discovery_pox.py`

from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# Store MAC to port mapping
mac_to_port = {}

# Store discovered hosts
hosts = {}


def _handle_ConnectionUp(event):
    log.info("Switch connected: %s", event.connection.dpid)


def _handle_PacketIn(event):
    packet = event.parsed
    if not packet:
        return

    dpid = event.connection.dpid
    in_port = event.port

    mac_to_port.setdefault(dpid, {})

    src = str(packet.src)
    dst = str(packet.dst)

    # Learn MAC address
    mac_to_port[dpid][src] = in_port

    # Host discovery
    if src not in hosts:
        hosts[src] = (dpid, in_port)
        log.info("Host discovered: MAC=%s Switch=%s Port=%s", src, dpid, in_port)

    # ARP packet logging
    arp_pkt = packet.find('arp')
    if arp_pkt:
        log.info("ARP: %s -> %s (%s -> %s)", src, dst,
                 arp_pkt.protosrc, arp_pkt.protodst)

    # IP packet logging
    ip_pkt = packet.find('ipv4')
    if ip_pkt:
        log.info("IP: %s -> %s (%s -> %s)", src, dst,
                 ip_pkt.srcip, ip_pkt.dstip)

    # Learning switch logic
    if dst in mac_to_port[dpid]:
        out_port = mac_to_port[dpid][dst]

        # Install flow rule
        fm = of.ofp_flow_mod()
        fm.match.dl_src = packet.src
        fm.match.dl_dst = packet.dst
        fm.actions.append(of.ofp_action_output(port=out_port))
        event.connection.send(fm)

        log.info("Flow installed: %s -> %s via port %s",
                 src, dst, out_port)
    else:
        # Flood if destination unknown
        out_port = of.OFPP_FLOOD

    # Send packet out
    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=out_port))
    event.connection.send(msg)


def launch():
    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("Host Discovery POX controller started")