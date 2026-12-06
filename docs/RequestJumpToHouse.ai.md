+++
title = "RequestJumpToHouse"
api_version = "101051"
category = "Group & Instance"
+++

# RequestJumpToHouse

Initiates a jump to a specific house location.

## Signature

```lua
RequestJumpToHouse(houseId, jumpOutside)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to jump to. |
| jumpOutside | bool | A boolean flag determining whether to jump outside the house. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local houseId = dialog.data.marketProductData:GetHouseId()
RequestJumpToHouse(houseId)
SCENE_MANAGER:RequestShowLeaderBaseScene()
