+++
title = "AppendQuestName"
api_version = "101051"
category = "General"
+++

# AppendQuestName

Appends the name of the specified quest to a tooltip.

## Signature

```lua
AppendQuestName(luaindex questIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | The index of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local tooltip = ZO_WorldMap_GetTooltipForMode(ZO_MAP_TOOLTIP_MODE.INFORMATION)
local questIndex = 1
tooltip:AppendQuestName(questIndex)
