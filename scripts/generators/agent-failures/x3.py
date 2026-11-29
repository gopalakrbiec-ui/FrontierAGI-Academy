sec('perms', 'Permission settings for coding agents',
tbl(['Setting', 'Effect', 'Use for'], [
['Ask before every command', 'Safest; slow; approval fatigue', 'New projects, production access'],
['Allow-list safe commands', 'Tests, linters, reads run freely', 'Day-to-day work'],
['Deny-list dangerous commands', 'Blocks rm -rf, DROP, destroy, force-push', 'Always'],
['Run in a container or worktree', 'Damage stays in a copy', 'Long autonomous runs'],
['Fully automatic', 'Fast; relies on the sandbox', 'Only inside a sandbox with no secrets']]) +
'<p>Most coding agents offer some version of these modes; names differ by product ⚠️. Approving a command is only a control if the person can see what it will do (DataTalks.Club).</p>')
sec('backups', 'Backups the agent cannot touch',
pts('Store backups in a different account or project from the one the agent can change.', 'Do not let the same infrastructure-as-code state manage both the database and its backups.', 'Test restores; Replit’s rollback worked even though the agent said it would not, and recovery estimates from agents are not reliable.', 'Commit to version control before every agent session on local files.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Are coding agents too dangerous to use?', 'No; these cases are a small share of daily use, but the damage is large when it happens. Guards make it rare.'],
['Who is at fault when the user approved the command?', 'Both: the tool should make effects clear, and approvals should be rare enough to be read.'],
['Why include unverified reports?', 'They match the confirmed pattern; we label them ⚠️ and do not rely on their numbers.']]))
