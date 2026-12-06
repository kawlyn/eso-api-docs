+++
title = "GetNumHouseToursTopRecommendedHouseNotifications"
api_version = "101051"
category = "General"
+++

# GetNumHouseToursTopRecommendedHouseNotifications

Returns the number of house tours currently on the top recommended list.

## Signature

```lua
GetNumHouseToursTopRecommendedHouseNotifications()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numNotifications | integer | The number of house tours currently on the top recommended list. |

## Example

```lua
local numNotifications = GetNumHouseToursTopRecommendedHouseNotifications()
for notificationIndex = 1, numNotifications do
    local houseId = GetHouseToursTopRecommendedHouseNotification(notificationIndex)
    print("Recommended house ID: " .. houseId)
end
