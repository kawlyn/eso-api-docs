+++
title = "HousingEditorRequestRemoveSelectedPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestRemoveSelectedPathNode

Requests the removal of the currently selected path node in the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorRequestRemoveSelectedPathNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request to remove the selected path node. |

## Example

```lua
local result = HousingEditorRequestRemoveSelectedPathNode()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
