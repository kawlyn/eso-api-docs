+++
title = "HousingEditorCanCollectibleBePathed"
api_version = "101051"
category = "Collectibles"
+++

# HousingEditorCanCollectibleBePathed

Determines if a specific collectible can be placed in the housing editor.

## Signature

```lua
HousingEditorCanCollectibleBePathed(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBePathed | bool | True if the collectible can be placed, false otherwise. |

## Example

```lua
local canPlace = HousingEditorCanCollectibleBePathed(12345)
