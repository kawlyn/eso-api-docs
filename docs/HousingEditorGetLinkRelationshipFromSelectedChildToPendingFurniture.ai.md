+++
title = "HousingEditorGetLinkRelationshipFromSelectedChildToPendingFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorGetLinkRelationshipFromSelectedChildToPendingFurniture

Determines the relationship status between a selected child item and a pending furniture item in the housing editor.

## Signature

```lua
HousingEditorGetLinkRelationshipFromSelectedChildToPendingFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | HousingPendingLinkRelationship | The relationship status between the selected child and the pending furniture. |

## Example

```lua
local linkResult = HousingEditorGetLinkRelationshipFromSelectedChildToPendingFurniture()
if linkResult == HOUSING_EDITOR_PENDING_LINK_RELATIONSHIP_LINKED_TO_PARENT then
    -- Handle linked to parent case
elseif linkResult == HOUSING_EDITOR_PENDING_LINK_RELATIONSHIP_LINKED_AS_CHILD then
    -- Handle linked as child case
end
