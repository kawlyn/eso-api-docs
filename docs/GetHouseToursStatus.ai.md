+++
title = "GetHouseToursStatus"
api_version = "101051"
category = "General"
+++

# GetHouseToursStatus

Returns the current status of house tours.

## Signature

```lua
GetHouseToursStatus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | HouseToursStatus | The current status of house tours. |

## Example

```lua
if GetHouseToursStatus() ~= HOUSE_TOURS_STATUS_READY then
