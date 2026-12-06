+++
title = "HousingEditorRequestKickOccupant"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestKickOccupant

Requests to kick an occupant from a housing editor instance.

## Signature

```lua
HousingEditorRequestKickOccupant(luaindex occupantIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| occupantIndex | luaindex | The index of the occupant to kick. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the kick request. |

## Example

```lua
local result = HousingEditorRequestKickOccupant(dialog.data.index)
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
