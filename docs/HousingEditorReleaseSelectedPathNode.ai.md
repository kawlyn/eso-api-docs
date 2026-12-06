+++
title = "HousingEditorReleaseSelectedPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorReleaseSelectedPathNode

Releases the currently selected path node in the housing editor.

## Signature

```lua
HousingEditorReleaseSelectedPathNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | The result of the release operation. |

## Example

```lua
local result = HousingEditorReleaseSelectedPathNode()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
self:UpdateKeybinds()
