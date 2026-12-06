+++
title = "HousingEditorRequestChangeFurniturePathData"
api_version = "101051"
category = "General"
+++

# HousingEditorRequestChangeFurniturePathData

Requests a change to the path data of a specific piece of furniture in the housing editor.

## Signature

```lua
HousingEditorRequestChangeFurniturePathData(*id64* _furnitureId_, *[FurniturePathState|#FurniturePathState]* _newState_, *[PathFollowType|#PathFollowType]* _newFollowType_, *bool* _newConformToGround_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| furnitureId | id64 | The unique identifier of the furniture item. |
| newState | [FurniturePathState|#FurniturePathState] | The new state for the furniture path. |
| newFollowType | [PathFollowType|#PathFollowType] | The new type for how the furniture follows the path. |
| newConformToGround | bool | Whether the furniture should conform to the ground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the request. |

## Example

No examples found in call sites.
