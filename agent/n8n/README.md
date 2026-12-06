# n8n: ICS Marketing bot listener

Live workflow: "ICS Marketing bot listener" (id IVmuy5W8N6jz5jRy) on automation.intelliconnect.ae, personal project of Tariq. Built through the n8n MCP on 6 Dec 2026. `ics_marketing_bot_listener.json` is the older import file (Google Sheets version) and is kept for reference only.

Current mode (D41): notifications only. Decide answers any message or button tap with a pointer to the approval email and logs it with processed Yes. The approve and change branches stay in the workflow for Rollout 2 but no message carries buttons now.

Flow: Telegram Trigger (message, callback_query; user ID 5850682834 only), then Decide (code: keeps the pending change ID in workflow static data), then Log approval (n8n Data Table insert), then:
- Button tap: Answer tap (toast), then Approve: Mark approved (edits the message, buttons removed); Change: Ask for change.
- Text message: Confirm message.

Log: n8n Data Table `ics_marketing_approvals` (id gig3ET8B7uol0YTk). Columns: time, approval_id, action, text, telegram_message_id, source, processed. Chosen over the Master Approvals tab so no Google credential is needed in n8n. The Approvals tab stays as the mirror the agent writes after it processes rows.

Setup:
1. Credential "Telegram account" (id sSA7RN6FdNME3yg8, Telegram API, bot token entered by Tariq in the n8n UI) on the trigger and the four Telegram nodes. The token never goes in chat or this repo.
2. Published 6 Dec 2026. Publishing registers the Telegram webhook; from then on TELEGRAM_GET_UPDATES through Composio stops working. Sending through Composio still works.

Agent rule: read data table rows where processed is No (n8n MCP get_data_table_rows), apply them, then set processed to Yes and mirror the row to the Master Approvals tab.
