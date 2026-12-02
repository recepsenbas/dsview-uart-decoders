# DSView UART Decoders

Line-oriented UART protocol decoders for [DSView](https://github.com/DreamSourceLab/DSView), created and maintained by **M. Recep Senbas**.

The project turns byte-by-byte UART captures into readable AT-command conversations and provides a chronological two-channel view with packet-relative timestamps.

![Dual UART Lines decoding results](docs/media/dual-uart-results.png)

## Included decoders

### Dual UART Lines

`dual_uart_lines` decodes two raw logic channels directly and presents traffic in three independently selectable result columns:

| Time | Channel | Message |
| --- | --- | --- |
| `000000.000 ms` | `CH0` | `+CPIN: READY` |
| `000000.000 ms` | `CH0` | `OK` |
| `000003.000 ms` | `CH1` | `AT+CSQ` |

Features:

- Two independent UART inputs in one chronological result stream
- Configurable baud rate, data bits, parity and per-channel inversion
- CR, LF and CRLF line handling
- Packet-relative timestamps
- Configurable idle gap for grouping multiple lines into the same packet time
- Independently hideable `Time`, `Channel`, `Message` and `Warnings` columns
- Optional CH1 emphasis for visually separating directions
- Framing and parity warnings

### UART Line / AT Command

`uart_line_at` stacks on DSView's built-in `1:UART` decoder and groups individual UART bytes into readable CR/LF-delimited text lines.

This is useful when only one UART signal is needed or when the built-in UART decoder is already part of a decoder stack.

## Compatibility

| Component | Status |
| --- | --- |
| DSView 1.3.2 on macOS | Tested |
| DSLogic Plus | Tested with live UART traffic |
| 115200 baud, 8-N-1 | Tested |
| Other DSLogic devices | Expected to work; reports welcome |
| Windows and Linux builds of DSView | Not yet independently verified |

The decoders operate on captured logic samples and do not depend on a specific DSLogic model. Hardware and platform reports are welcome through GitHub Issues.

## Installation

### macOS

Copy both decoder directories into DSView:

```text
/Applications/DSView.app/Contents/MacOS/decoders/
```

The resulting layout should be:

```text
/Applications/DSView.app/Contents/MacOS/decoders/dual_uart_lines/
/Applications/DSView.app/Contents/MacOS/decoders/uart_line_at/
```

Restart DSView completely after installation or upgrades.

### Other platforms

Locate the `decoders` directory used by your DSView installation and copy the two directories from this repository into it. If your installation uses a different path, please open an issue so it can be documented here.

## Dual UART setup

1. Add the **Dual UART Lines** decoder.
2. Map `UART CH0` and `UART CH1` to the two physical logic channels.
3. Set the baud rate and framing options. The defaults are `115200`, 8 data bits, no parity.
4. Adjust **New packet gap (ms)** if related response lines receive different timestamps. The default is 10 ms.
5. Use the eye controls beside the annotation rows to show or hide Time, Channel, Message and Warnings.

Packet grouping is evaluated independently per channel. Consecutive lines such as `+CPIN: READY` and `OK` share one timestamp when the gap between them is below the configured threshold.

## UART Line / AT Command setup

1. Add DSView's built-in **1:UART** decoder and configure the signal.
2. Stack **UART Line / AT Command** on top of it.
3. Select whether RX/TX direction prefixes and empty lines should be displayed.

## Demo video

Watch the complete installation and live DSLogic demonstration on YouTube:

[![Watch the DSView Dual UART Decoder demonstration](docs/media/youtube-thumbnail.png)](https://youtu.be/mSHQ5B1Vkns)

Direct link: https://youtu.be/mSHQ5B1Vkns

## Screenshots

### Live two-channel capture

The decoder reads both raw UART signals while the result table keeps complete messages in chronological order.

![DSView waveform and decoded UART conversation](docs/media/dual-uart-waveform.png)

<details>
<summary>Open the full DSView session screenshot</summary>

![Full DSView capture session](docs/media/full-session.png)

</details>

### Before and after

The built-in ASCII view emits one result row per byte. The line-oriented decoder groups those bytes into complete messages with packet timestamps and channel information.

| Byte-by-byte UART output | Dual UART Lines output |
| --- | --- |
| <img src="docs/media/before-byte-view.png" alt="Byte-by-byte UART decoding" width="480"> | <img src="docs/media/dual-uart-results.png" alt="Line-oriented dual UART decoding" width="480"> |

### Configuration and column visibility

| Decoder settings | Selectable result columns |
| --- | --- |
| <img src="docs/media/dual-uart-settings.png" alt="Dual UART Lines decoder settings" width="420"> | <img src="docs/media/column-visibility.png" alt="Selectable decoding result columns" width="420"> |

Additional image details are documented in [docs/SCREENSHOTS.md](docs/SCREENSHOTS.md).

## Development

Run the unit tests without requiring DSView:

```bash
python3 -m unittest discover -s tests -v
```

The test harness supplies a small `sigrokdecode` stub and verifies line handling, packet timestamp grouping and channel formatting.

## Collaboration

This project is open to community use, bug reports and pull requests.

M. Recep Senbas is also open to collaboration on:

- Custom DSView and sigrok protocol decoders
- Proprietary or undocumented serial-protocol analysis
- Embedded-system debugging tools
- STM32, LoRa, NB-IoT and IoT device integrations
- Decoder validation with real hardware captures

Use [GitHub Issues](https://github.com/recepsenbas/dsview-uart-decoders/issues) for proposals and collaboration requests.

## License

Copyright (C) 2026 M. Recep Senbas.

Licensed under the GNU General Public License, version 2 or later. See [LICENSE](LICENSE).

DSView is a separate project maintained by DreamSourceLab. This repository is not an official DreamSourceLab product.
