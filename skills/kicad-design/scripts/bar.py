"""A scalable two-layer LED bar example. All dimensions in mm."""


def led_bar(count=16):
    # Positive rail on front, return rail on back. One plated via per cathode.
    parts = {
        "J1": {
            "symbol": "Connector_Generic:Conn_01x02",
            "footprint": "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical",
            "value": "Power",
            "at": [3, 4],
            "pins": {"1": "VIN", "2": "GND"},
        }
    }
    silk = [["J1", 3, 1.5], ["+", 5.5, 4], ["-", 5.5, 6.54], ["K", 5.5, 14]]
    front = ["VIN", "F.Cu", [3, 4]]
    back = ["GND", "B.Cu", [3, 6.54], [3, 16.5]]
    tracks, vias = [front, back], []
    for i in range(1, count + 1):
        x, net = 4 + 5 * i, f"A{i}"
        parts[f"R{i}"] = {
            "symbol": "Device:R",
            "footprint": "Resistor_SMD:R_0805_2012Metric",
            "at": [x, 7],
            "rotation": 270,
            "value": "1k",
            "pins": {"1": "VIN", "2": net},
        }
        parts[f"D{i}"] = {
            "symbol": "Device:LED",
            "footprint": "LED_SMD:LED_0805_2012Metric",
            "at": [x, 13],
            "rotation": 90,
            "value": "Red",
            "pins": {"1": "GND", "2": net},
        }
        silk.extend([[f"R{i}", x, 1.8], [f"D{i}", x, 18.7]])
        front.append([x, 4])
        back.append([x, 16.5])
        tracks.extend(
            [
                ["VIN", "F.Cu", [x, 4], [x, 6.0875]],
                [net, "F.Cu", [x, 7.9125], [x, 12.0625]],
                ["GND", "F.Cu", [x, 13.9375], [x, 16.5]],
            ]
        )
        vias.append(["GND", x, 16.5, 0.8, 0.4])
    return {
        "size": [7 + 5 * count, 21],
        "parts": parts,
        "silk": silk,
        "widths": {"VIN": 0.5, "GND": 0.5},
        "vias": vias,
        "tracks": tracks,
    }
