+++
title = "GetHouseToursTopRecommendedHouseNotification"
api_version = "101051"
category = "General"
+++

# GetHouseToursTopRecommendedHouseNotification

Returns the house ID for a specific notification index in the list of top recommended house tours.

## Signature

```lua
GetHouseToursTopRecommendedHouseNotification(luaindex notificationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| notificationIndex | luaindex | The index of the notification in the list of top recommended house tours. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house associated with the notification index. |

## Example

```lua
local numNotifications = GetNumHouseToursTopRecommendedHouseNotifications()
for notificationIndex = 1, numNotifications do
    local houseId = GetHouseToursTopRecommendedHouseNotification(notificationIndex)
    print("House ID: " .. houseId)
end
