+++
title = "GetSkillsAdvisorSuggestionLimit"
api_version = "101051"
category = "General"
+++

# GetSkillsAdvisorSuggestionLimit

Returns the maximum number of skill suggestions allowed.

## Signature

```lua
GetSkillsAdvisorSuggestionLimit()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| suggestionLimit | integer | The maximum number of skill suggestions allowed. |

## Example

```lua
local suggestionLimit = GetSkillsAdvisorSuggestionLimit()
print("Suggestion limit: " .. suggestionLimit)
