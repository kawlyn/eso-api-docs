+++
title = "GetCrownCrateNPCBoneWorldPosition"
api_version = "101051"
category = "General"
+++

# GetCrownCrateNPCBoneWorldPosition

Retrieves the world position of a specific bone on the Crown Crate NPC.

## Signature

```lua
GetCrownCrateNPCBoneWorldPosition(*string* _boneName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boneName | string | The name of the bone on the NPC to get the world position for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| particleEffectId | integer:nilable | The world position of the specified bone. |

## Example

```lua
local success, worldX, worldY, worldZ = GetCrownCrateNPCBoneWorldPosition(GetCrownCrateNPCCardThrowingBoneName())
if success then
    local localX, localY, localZ = self.manager:GetCameraLocalPositionFromWorldPosition(worldX, worldY, worldZ)
    self.packOpening:StartPrimaryDealAnimation(localX, localY, localZ)
end
