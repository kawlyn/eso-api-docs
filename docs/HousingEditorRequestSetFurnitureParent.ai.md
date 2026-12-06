+++
title = "HousingEditorRequestSetFurnitureParent"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestSetFurnitureParent

Requests to set the parent of a specific piece of furniture within the housing editor.

## Signature

```lua
HousingEditorRequestSetFurnitureParent(*id64* _childFurnitureId_, *id64* _parentFurnitureId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| childFurnitureId | id64 | The ID of the furniture piece to be moved. |
| parentFurnitureId | id64 | The ID of the furniture piece to become the parent. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

No examples found in call sites.
