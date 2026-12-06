+++
title = "DoBattlegroundContextsIntersect"
api_version = "101051"
category = "General"
+++

# DoBattlegroundContextsIntersect

Checks whether two battleground context IDs intersect.

## Signature

```lua
DoBattlegroundContextsIntersect(*integer* _context1_, *integer* _context2_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| context1 | integer | The first battleground context ID. |
| context2 | integer | The second battleground context ID. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| intersects | bool | True if the contexts intersect, otherwise false. |

## Example

```lua
if DoBattlegroundContextsIntersect(context1, context2) then
    -- Logic to execute if contexts intersect
end
