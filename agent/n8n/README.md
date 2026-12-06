# n8n: ICS Marketing bot listener

`ics_marketing_bot_listener.json` gives instant replies to Tariq's taps and messages on @ics_marketing_system_bot and logs each one to the Master **Approvals** tab.

Flow: Telegram Trigger, then Decide (code: acts only on chat 5850682834, keeps the pending change ID in workflow static data), then two branches:
- Row, then Log to Approvals tab (Google Sheets append: Time, Approval ID, Action, Text, Telegram message ID, Source, Processed).
- Button tap: Answer tap (toast), then Approve: Mark approved (edit message, buttons removed); Change: Ask for change. Text message: Confirm message.

Setup on automation.intelliconnect.ae:
1. Import the file (Workflows, Import from file).
2. Credential "ICS Marketing Bot" (Telegram API, bot token) on the trigger and the four Telegram nodes.
3. Google Sheets credential with access to the 00 Marketing Master on "Log to Approvals tab".
4. Activate. Activation registers the Telegram webhook; from then on TELEGRAM_GET_UPDATES through Composio stops working. Sending through Composio still works.

Agent rule: read new rows from the Approvals tab where Processed is No, apply them, set Processed to Yes with the run date.
