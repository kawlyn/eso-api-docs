+++
title = "HousingEditorCanRemoveAllChildrenFromPendingFurniture"
api_version = "101051"
category = "General"
+++

# HousingEditorCanRemoveAllChildrenFromPendingFurniture

Checks if all children can be removed from pending furniture and returns a result indicating success or failure.

## Signature

```lua
HousingEditorCanRemoveAllChildrenFromPendingFurniture()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | Returns a result indicating whether all children can be removed from pending furniture. |

## Example

```lua
if HousingEditorCanRemoveAllChildrenFromPendingFurniture() == HOUSING_REQUEST_RESULT_SUCCESS then
    -- Logic to remove children
end
