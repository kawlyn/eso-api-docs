+++
title = "GetLootTargetInfo"
api_version = "101051"
category = "General"
+++

# GetLootTargetInfo

Retrieves information about the current loot target, including its name, type, associated action, and ownership status.

## Signature

```lua
GetLootTargetInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the loot target. |
| targetType | [InteractTargetType|#InteractTargetType] | The type of the loot target. |
| actionName | string | The name of the action associated with the loot target. |
| isOwned | bool | A boolean indicating if the loot target is owned. |

## Example

```lua
local name, targetType, actionName, isOwned = GetLootTargetInfo()
if name ~= "" then
    if targetType == INTERACT_TARGET_TYPE_ITEM then
        name = zo_strformat(SI_TOOLTIP_ITEM_NAME, name)
    end
end
