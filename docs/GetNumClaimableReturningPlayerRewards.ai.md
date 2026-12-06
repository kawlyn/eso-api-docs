+++
title = "GetNumClaimableReturningPlayerRewards"
api_version = "101051"
category = "General"
+++

# GetNumClaimableReturningPlayerRewards

Returns the number of returning player rewards that can be claimed.

## Signature

```lua
GetNumClaimableReturningPlayerRewards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numClaimableRewards | integer | The number of returning player rewards that can be claimed. |

## Example

```lua
local index = 1
if index > GetNumClaimableReturningPlayerRewards() then
    control.icon:SetDesaturation(1)
end
