+++
title = "SetGenericSelectorChoice"
api_version = "101051"
category = "General"
+++

# SetGenericSelectorChoice

Sets the choice index on the tooltip to display information about a specific item.

## Signature

```lua
SetGenericSelectorChoice(luaindex choiceIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| choiceIndex | luaindex | The index of the choice to set on the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local index = 5
InformationTooltip:SetGenericSelectorChoice(index)
