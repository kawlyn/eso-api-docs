+++
title = "GetKeepUnderAttack"
api_version = "101051"
category = "General"
+++

# GetKeepUnderAttack

Checks whether a specific keep is currently under attack.

## Signature

```lua
GetKeepUnderAttack(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| underAttack | bool | True if the keep is under attack, otherwise false. |

## Example

```lua
local keepUnderAttack = GetKeepUnderAttack(keepId, bgContext)
if keepUnderAttack then
    -- Handle the under attack state
end
