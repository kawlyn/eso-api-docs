+++
title = "CanSendLFMRequest"
api_version = "101051"
category = "General"
+++

# CanSendLFMRequest

Checks if the player is allowed to send a Looking For More request.

## Signature

```lua
CanSendLFMRequest()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canSendLFMRequest | bool | True if the player can send an LFM request, false otherwise. |

## Example

```lua
if CanSendLFMRequest() then
    local activityId = GetCurrentLFGActivityId()
    -- Logic to handle LFM request
end
