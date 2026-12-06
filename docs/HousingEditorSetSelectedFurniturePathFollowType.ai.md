+++
title = "HousingEditorSetSelectedFurniturePathFollowType"
api_version = "101051"
category = "General"
+++

# HousingEditorSetSelectedFurniturePathFollowType

Sets the path follow type for the selected furniture in the housing editor and returns the result of the request.

## Signature

```lua
HousingEditorSetSelectedFurniturePathFollowType(*[PathFollowType|#PathFollowType]* _newPathType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| newPathType | [PathFollowType|#PathFollowType] | The type of path follow behavior to set for the selected furniture. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

```lua
local result = HousingEditorSetSelectedFurniturePathFollowType(PATH_FOLLOW_TYPE_WALK)
ZO_AlertEvent(EVENT_HOUSING_EDITOR_REQUEST_RESULT, result)
