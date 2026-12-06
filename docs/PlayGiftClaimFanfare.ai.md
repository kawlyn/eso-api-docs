+++
title = "PlayGiftClaimFanfare"
api_version = "101051"
category = "General"
+++

# PlayGiftClaimFanfare

Triggers a visual fanfare effect when a gift is claimed.

## Signature

```lua
PlayGiftClaimFanfare()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if self:IsReceivedGift() then
    PlayGiftClaimFanfare()
else
    PlayGiftThankedFanfare()
end
