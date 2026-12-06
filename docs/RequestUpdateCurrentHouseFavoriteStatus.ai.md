+++
title = "RequestUpdateCurrentHouseFavoriteStatus"
api_version = "101051"
category = "General"
+++

# RequestUpdateCurrentHouseFavoriteStatus

Requests an update to the favorite status of the current house based on the specified operation type.

## Signature

```lua
RequestUpdateCurrentHouseFavoriteStatus(*[HouseTourFavoriteOperationType|#HouseTourFavoriteOperationType]* _operationType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| operationType | HouseTourFavoriteOperationType | Determines whether to create or delete the favorite status for the current house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isFavoriteChecked = self:IsFavoriteOptionSelected()
if isFavoriteChecked ~= IsCurrentHouseFavorite() then
    local operationType = isFavoriteChecked and HOUSE_TOURS_FAVORITE_OPERATION_TYPE_CREATE or HOUSE_TOURS_FAVORITE_OPERATION_TYPE_DELETE
    RequestUpdateCurrentHouseFavoriteStatus(operationType)
end
