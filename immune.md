# IMMUNE · Recovery verification for tool-using agents

Independent final-year systems research

A database can save a change even if the tool that requested it never receives a reply. IMMUNE checks PostgreSQL directly to establish what happened.

The experiment covered ten scenarios in 200 controlled trials. In 80 trials, the test deliberately dropped the response after the database committed the write. A separate benchmark tests how the operations available to a controller affect its recovery decision. Testing with a live agent remains open.

[Trial counts by scenario](trial_counts.json)

[IMMUNE repository and executable recovery experiment](https://github.com/sath17-o/IMMUNE)
