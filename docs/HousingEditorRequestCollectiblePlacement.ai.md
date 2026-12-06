+++
title = "HousingEditorRequestCollectiblePlacement"
api_version = "101051"
category = "Collectibles"
+++

# HousingEditorRequestCollectiblePlacement

Requests the placement of a collectible in the housing editor at specified world coordinates and rotation angles.

## Signature

```lua
HousingEditorRequestCollectiblePlacement(*integer* _collectibleId_, *integer* _worldX_, *integer* _worldY_, *integer* _worldZ_, *number* _pitchRadians_, *number* _yawRadians_, *number* _rollRadians_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to place. |
| worldX | integer | The world X coordinate for placement. |
| worldY | integer | The world Y coordinate for placement. |
| worldZ | integer | The world Z coordinate for placement. |
| pitchRadians | number | The pitch rotation in radians. |
| yawRadians | number | The yaw rotation in radians. |
| rollRadians | number | The roll rotation in radians. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the placement request. |

## Example

No examples found in call sites.
