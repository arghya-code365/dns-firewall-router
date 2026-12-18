# dns-firewall-router

A lightweight Python simulation of how real-world internet traffic flows through a **Firewall** and **DNS Server** before reaching its destination.

Built by **Arghya** (`arghya-code365`) as a Version 1 (MVP) networking project.

## How It Works
1. **User Input (`user.py`)**: Collects the sender's IP address, target recipient name (automatically cleaned with `.lower().strip()`), and message[span_4](start_span)[span_4](end_span).
2. **Firewall Check (`main.py`)**: Checks the sender's IP against a `set`-based blocklist (`block_ip`) before processing the request[span_5](start_span)[span_5](end_span).
3. **DNS Lookup & Routing (`main.py`)**: Verifies whether the recipient exists in the server `dictionary` and routes the message accordingly[span_6](start_span)[span_6](end_span).

## Project Structure
- `main.py` — Core engine containing the DNS table, firewall blocklist, and routing functions[span_7](start_span)[span_7](end_span).
- `user.py` — Client interface to send messages through the firewall and DNS router[span_8](start_span)[span_8](end_span).

## How to Run
Make sure Python 3 is installed, then run `user.py` from your terminal:

```bash
python user.py
Planned for Version 2
Admin panel (admin.py) to dynamically block/unblock IPs and add new users.
Interactive IP input and message delivery logging.
Passing and displaying the actual message content inside the router output.