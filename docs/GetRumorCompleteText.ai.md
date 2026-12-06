+++
title = "GetRumorCompleteText"
api_version = "101051"
category = "General"
+++

# GetRumorCompleteText

Returns the text describing the completion of a rumor.

## Signature

```lua
GetRumorCompleteText(*integer* _rumorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| completeText | string | The text describing the rumor's completion. |

## Example

```lua
local rumorId = 12345
local completeText = GetRumorCompleteText(rumorId)
