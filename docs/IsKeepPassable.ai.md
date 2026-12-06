+++
title = "IsKeepPassable"
api_version = "101051"
category = "General"
+++

# IsKeepPassable

Checks whether a keep is passable based on the provided keep ID and battleground context.

## Signature

```lua
IsKeepPassable(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to check. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPassable | bool | True if the keep is passable, false otherwise. |

## Example

No examples found in call sites.
