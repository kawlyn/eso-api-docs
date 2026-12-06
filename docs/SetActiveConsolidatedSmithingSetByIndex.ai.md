+++
title = "SetActiveConsolidatedSmithingSetByIndex"
api_version = "101051"
category = "General"
+++

# SetActiveConsolidatedSmithingSetByIndex

Sets the currently active consolidated smithing set based on the provided index.

## Signature

```lua
SetActiveConsolidatedSmithingSetByIndex(*luaindex:nilable* _setIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| setIndex | luaindex:nilable | The index of the smithing set to activate. If nil, the default category is activated. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetActiveConsolidatedSmithingSetByIndex(selectedData:GetSetIndex())
