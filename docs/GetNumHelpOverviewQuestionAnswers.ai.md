+++
title = "GetNumHelpOverviewQuestionAnswers"
api_version = "101051"
category = "General"
+++

# GetNumHelpOverviewQuestionAnswers

Returns the number of question-answer pairs available in the help overview.

## Signature

```lua
GetNumHelpOverviewQuestionAnswers()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| length | integer | None |

## Example

```lua
local numQAs = GetNumHelpOverviewQuestionAnswers()

for i = 1, numQAs do
    -- Process each question-answer pair
end
