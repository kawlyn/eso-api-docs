+++
title = "HousingEditorRequestPlaceSelectedPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestPlaceSelectedPathNode

Requests the placement of the currently selected path node in the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorRequestPlaceSelectedPathNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the placement request. |

## Example

```lua
local result = HousingEditorRequestPlaceSelectedPathNode()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
