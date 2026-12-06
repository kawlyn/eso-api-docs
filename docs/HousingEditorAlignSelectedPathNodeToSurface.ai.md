+++
title = "HousingEditorAlignSelectedPathNodeToSurface"
api_version = "101051"
category = "General"
+++

# HousingEditorAlignSelectedPathNodeToSurface

Aligns the selected path node to the surface and returns the result of the operation.

## Signature

```lua
HousingEditorAlignSelectedPathNodeToSurface()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the alignment operation. |

## Example

```lua
local result = HousingEditorAlignSelectedPathNodeToSurface()
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
