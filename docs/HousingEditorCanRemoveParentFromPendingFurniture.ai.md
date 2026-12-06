+++
title = "HousingEditorCanRemoveParentFromPendingFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorCanRemoveParentFromPendingFurniture

Checks if a parent can be removed from pending furniture and returns a result indicating success.

## Signature

```lua
HousingEditorCanRemoveParentFromPendingFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingRequestResult | Indicates whether the parent can be removed from pending furniture. |

## Example

```lua
local linkResult = HousingEditorGetLinkRelationshipFromSelectedChildToPendingFurniture()
if linkResult == HOUSING_EDITOR_PENDING_LINK_RELATIONSHIP_INVALID then
    return HousingEditorCanRemoveParentFromPendingFurniture() == HOUSING_REQUEST_RESULT_SUCCESS
end
