+++
title = "IsCurrentlyPreviewing"
api_version = "101051"
category = "General"
+++

# IsCurrentlyPreviewing

Checks whether the player is currently viewing an item or chapter in preview mode.

## Signature

```lua
IsCurrentlyPreviewing()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreviewing | bool | True if the player is currently previewing an item or chapter, false otherwise. |

## Example

```lua
if IsCurrentlyPreviewing() then
    return GetString(SI_REWARD_END_PREVIEW_ACTION)
end
