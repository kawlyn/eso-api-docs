+++
title = "HasReceivedPromotionalEventUpdate"
api_version = "101051"
category = "General"
+++

# HasReceivedPromotionalEventUpdate

Checks whether the player has received an update regarding promotional events.

## Signature

```lua
HasReceivedPromotionalEventUpdate()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasReceivedUpdate | bool | True if the player has received the update, false otherwise. |

## Example

```lua
local waitingForPromotionalEvents = not HasReceivedPromotionalEventUpdate()
