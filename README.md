# Ashby Remote Job Validator

Before importing a job into a fully remote feed, check the employer's workplace type, location wording and any office requirement. This Python Actor reads public Ashby boards and exports one record per posting. Use boards you operate or have permission to process.

In a December 2, 2026 Pacific snapshot of the OpenAI, Linear, Ramp and Notion boards, 920 postings had `isRemote=true`. Of those, 844 also said `workplaceType=Hybrid`. Both fields can be accurate for the employer's purposes. A feed promising fully remote jobs needs the distinction. [Ashby posting API](https://developers.ashbyhq.com/docs/public-job-posting-api)

| Employer's fields or wording | Import decision |
| --- | --- |
| Remote, with an explicit location | Include, with the location evidence |
| Hybrid, including jobs also flagged remote | Keep in the hybrid feed |
| Remote with a stated transition to required office attendance | Mark for review |
| Workplace type missing | Mark for review |

### Try it on your board

Download the [free field checker](check_fields.py) and an Ashby JSON export you are allowed to process. Run it locally with Python 3.10 or later. It counts discrepancies between the two structured fields on explicitly listed jobs so you can estimate the review workload for your own feed. For authorized cross-company aggregation, employers can opt in to an [Ashby partner job feed](https://developers.ashbyhq.com/docs/dedicated-partner-job-feeds).

```sh
python check_fields.py board.json
```

Try it with the [fictional board](examples/board.json), then inspect the [CSV produced by the full validator](examples/remote-jobs.csv). Compare the decision, source fields, salary currency and pay period against the posting. A listed office address alone cannot establish where a remote employee is eligible to work.

### Join the operator pilot

The local preview is free. The proposed hosted price is **US$4 per 1,000 delivered records**, with a zero start fee. Store checkout is pending. We are looking for job-board operators who can compare the output against a feed they manage. Share the number of rows you checked, a classification you would change and whether you would use the hosted version at that price. The feedback form is public. Please omit private feeds, credentials and personal contact details. [Join the pilot](https://github.com/zjmwqx/ashby-remote-job-validator/issues/new?template=pilot-feedback.yml)
