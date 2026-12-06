+++
title = "IsESOPlusSubscriber"
api_version = "101051"
category = "General"
+++

# IsESOPlusSubscriber

Checks whether the current player account is an ESO Plus subscriber.

## Signature

```lua
IsESOPlusSubscriber()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isESOPlusSubscriber | bool | True if the player is an ESO Plus subscriber, false otherwise. |

## Example

```lua
local canUnlockWithSubscription = not IsESOPlusSubscriber() and collectibleData:IsUnlockedViaSubscription()
if canUnlockWithSubscription then
    -- Logic to unlock content via subscription
end
