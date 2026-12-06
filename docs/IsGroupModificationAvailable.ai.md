+++
title = "IsGroupModificationAvailable"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupModificationAvailable

Checks if the player can modify the group by inviting or removing players.

## Signature

```lua
IsGroupModificationAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAvailable | bool | True if the player can modify the group, false otherwise. |

## Example

```lua
if IsGroupModificationAvailable() then
    -- Show group invite button
end
