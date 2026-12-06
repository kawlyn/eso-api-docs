+++
title = "GetUnitReaction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetUnitReaction

Returns the reaction type of the specified unit.

## Signature

```lua
GetUnitReaction(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unitReaction | [UnitReactionType|#UnitReactionType] | The reaction type of the unit. |

## Example

```lua
local reaction = GetUnitReaction("reticleover")
