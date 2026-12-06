+++
title = "GetRecallCooldown"
api_version = "101051"
category = "General"
+++

# GetRecallCooldown

Returns the remaining time and total duration of the player's recall cooldown in milliseconds.

## Signature

```lua
GetRecallCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| remain | integer | The remaining time of the recall cooldown in milliseconds. |
| duration | integer | The total duration of the recall cooldown in milliseconds. |

## Example

```lua
local _, premiumTimeLeft = GetRecallCooldown()
if premiumTimeLeft == 0 then
    -- Recall is available
end
