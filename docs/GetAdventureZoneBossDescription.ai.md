+++
title = "GetAdventureZoneBossDescription"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossDescription

Retrieves the description text for an adventure zone boss to display in tooltips.

## Signature

```lua
GetAdventureZoneBossDescription(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss | The adventure zone boss object. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bossDescription | string | The description text of the boss. |

## Example

```lua
descriptionSection:AddLine(GetAdventureZoneBossDescription(boss), self:GetStyle("bodyDescription"))
