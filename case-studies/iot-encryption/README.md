# Encryption in IoT communications

**University research · MQTT, CoAP and Zigbee**

## Research question

Where does encryption protect a message as it moves between a device, a gateway and an application?

I compared protocol specifications, published vulnerabilities and deployment examples. I focused on how configuration changes the protection a device actually receives.

## Questions for a design review

| Protocol | What to check |
| --- | --- |
| MQTT | Does the connection to the broker use TLS? How does the client verify the broker’s identity? |
| CoAP | Which security mechanism protects the message? Where does that protection end if a proxy forwards it? |
| Zigbee | How are keys distributed when devices join? Which devices share the same network key? |

The practical lesson is to trace the message across each boundary. A secure connection to a gateway leaves a separate question about how the gateway handles the data afterwards.

This is a research summary. It requires no software setup and contains no device data or exploit code.

[Back to the portfolio](../../README.md)
