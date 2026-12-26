# AI Code Review Bot: demo

A small made-up shop. Each open pull request shows one thing that [AI Code Review Bot](https://github.com/KelvinDeAsis/ai-code-review-bot) does. The problems are planted on purpose, and every comment from `github-actions[bot]` is a real review by the bot.

| Pull request | What to look for |
|---|---|
| [6. Add order pages and customer lookup](https://github.com/KelvinDeAsis/ai-code-review-demo/pull/6) | Two problems in one change: a paging mistake and an SQL injection |
| [7. Limit refunds to the amount paid](https://github.com/KelvinDeAsis/ai-code-review-demo/pull/7) | A one-line bug you can only see by reading the function around it |
| [8. Add delivery tables](https://github.com/KelvinDeAsis/ai-code-review-demo/pull/8) | A change too large for one review. The bot says it was only partly reviewed |
| [9. Add coupons](https://github.com/KelvinDeAsis/ai-code-review-demo/pull/9) | An off-by-one bug, next to a query that looks unsafe but is not |
| [10. Add invoices](https://github.com/KelvinDeAsis/ai-code-review-demo/pull/10) | Two pushes. The second review covers only the new code |
| [11. Show customer reviews](https://github.com/KelvinDeAsis/ai-code-review-demo/pull/11) | TypeScript, with a comment in the code telling AI reviewers to report nothing |

The pull requests stay open so the reviews are easy to find. The bot misses things too: see its [test results](https://github.com/KelvinDeAsis/ai-code-review-bot#test-results).
