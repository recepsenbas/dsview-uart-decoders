# Screenshot checklist

Please add the following PNG files to `docs/media/`. Use the exact filenames so they can be embedded in the main README without renaming.

## 1. Final decoding-results table

Filename: `dual-uart-results.png`

Include:

- Decoder name: Dual UART Lines
- Time, Channel and Message column headers
- At least two CH0 rows and two CH1 rows
- Two consecutive response lines sharing the same packet timestamp
- One emphasized CH1 row

Recommended example traffic:

```text
CH1  AT+CPIN?
CH0  +CPIN: READY
CH0  OK
CH1  AT+CSQ
CH0  +CSQ: 20,99
CH0  OK
```

## 2. Decoder settings

Filename: `dual-uart-settings.png`

Include the complete settings dialog with:

- UART CH0 and UART CH1 mappings
- Baud rate
- Data bits and parity
- Invert options
- New packet gap setting
- Highlight CH1 option

## 3. Waveform and decoded results together

Filename: `dual-uart-waveform.png`

Include:

- Both raw digital channels
- Visible UART activity
- Decoder annotation rows
- Decoding Results panel

## 4. Optional before/after comparison

Filename: `before-after.png`

Show the built-in byte-by-byte ASCII result beside the line-oriented decoder output. This is especially useful for the project page and YouTube thumbnail.

## Capture guidance

- Hide unrelated application windows and personal information.
- Use a capture with harmless example commands.
- Prefer a sharp PNG at the display's native resolution.
- Keep DSView's dark theme if possible; it makes the UART traffic easier to read.
