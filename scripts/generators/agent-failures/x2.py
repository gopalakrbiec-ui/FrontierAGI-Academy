sec('where', 'Where injected instructions hide',
tbl(['Channel', 'Example in these cases', 'Who can write it'], [
['Chat input', '$1 Tahoe', 'Any user'],
['Email', 'EchoLeak', 'Anyone who can email you'],
['Issues, pull requests, comments', 'GitHub MCP', 'Anyone on a public repository'],
['Support tickets, forms', 'Supabase MCP', 'Any customer'],
['Web pages', 'Browser agents (see <a href="computer-use-safety.html">computer use</a>)', 'Any website'],
['Tool results, documents, file names', 'Common in research write-ups ⚠️', 'Whoever controls the tool or file']]))
sec('review', 'Worked example: reviewing the refund agent (made up)',
tbl(['Question', 'Answer', 'Action'], [
['Private data?', 'Customer records, order history', 'Keep, but scope to the current customer'],
['Untrusted content?', 'The customer’s message and attachments', 'Mark as data; never let it name tools or amounts'],
['A way out?', 'Email to customer; refund API', 'Allow-list recipients (the customer only); refund limits; human above $100'],
['Result', 'The trifecta is present but each leg is narrowed', 'Add injection tests to the eval set']]))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Can a better model fix prompt injection?', 'Models are getting better at resisting it, but no vendor claims it is solved; design for a tricked agent (our reading).'],
['Is MCP itself insecure?', 'The GitHub and Supabase cases worked through MCP servers behaving as designed; the risk is in permissions and untrusted text (see <a href="agent-protocols-mcp.html">MCP in depth</a>).'],
['Were real users harmed?', 'In these four cases, no confirmed victims were reported; three were researchers’ proofs of concept.']]))
