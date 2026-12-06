+++
title = "GetHelpOverviewQuestionAnswerPair"
api_version = "101051"
category = "General"
+++

# GetHelpOverviewQuestionAnswerPair

Retrieves the question and answer text for a specific index in the help overview.

## Signature

```lua
GetHelpOverviewQuestionAnswerPair(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the question-answer pair to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| question | string | The text of the question. |
| answer | string | The text of the answer. |

## Example

```lua
local questionText, answerText = GetHelpOverviewQuestionAnswerPair(i)
question:SetText(questionText)
answer:SetText(answerText)
