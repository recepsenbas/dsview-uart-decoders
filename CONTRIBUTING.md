# Contributing

Issues and pull requests are welcome.

When reporting a decoder problem, include:

- DSView version and operating system
- Logic-analyzer model
- Sample rate and UART settings
- Decoder settings
- A minimal capture file when it can be shared
- Expected and actual decoded output

Please remove credentials, device identifiers, phone numbers and other sensitive data from captures before uploading them.

Code contributions should remain compatible with the Python runtime bundled with DSView 1.3.2. Run the test suite before opening a pull request:

```bash
python3 -m unittest discover -s tests -v
```

New protocol ideas and collaboration requests can be opened as feature requests.
