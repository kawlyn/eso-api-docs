+++
title = "AppendTeamScore"
api_version = "101051"
category = "General"
+++

# AppendTeamScore

Adds team score information to a tooltip or information display for a specific team type and value.

## Signature

```lua
AppendTeamScore(*[TeamType|#TeamType]* _teamType_, *integer* _teamValue_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| teamType | [TeamType|#TeamType] | The team type to append scores for. |
| teamValue | integer | The specific team value or index to append scores for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = WINDOW_MANAGER:GetTopMostEnabledFgWindow()
local teamType = TEAM_TYPE_ALLIANCE
for i = 1, 3 do
    tooltip:AppendTeamScore(teamType, i)
end
