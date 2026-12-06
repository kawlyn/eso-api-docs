+++
title = "GetCrownCrateNPCCardThrowingBoneName"
api_version = "101051"
category = "General"
+++

# GetCrownCrateNPCCardThrowingBoneName

Returns the name of the bone used for throwing cards in Crown Crate NPC animations.

## Signature

```lua
GetCrownCrateNPCCardThrowingBoneName()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| boneName | string | The name of the bone used for throwing cards. |

## Example

```lua
local success, worldX, worldY, worldZ = GetCrownCrateNPCBoneWorldPosition(GetCrownCrateNPCCardThrowingBoneName())
