+++
title = "IsReturningPlayer"
api_version = "101051"
category = "General"
+++

# IsReturningPlayer

Checks if the player is a returning player to determine if specific promotional event logic or rewards announcements should be displayed.

## Signature

```lua
IsReturningPlayer()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isReturningPlayer | bool | True if the player is a returning player, otherwise false. |

## Example

```lua
if PROMOTIONAL_EVENT_PERSONAL_CAMPAIGN_MANAGER:IsReturningPlayer() then
    -- Logic to handle returning player
end
