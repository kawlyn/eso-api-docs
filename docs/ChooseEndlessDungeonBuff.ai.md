+++
title = "ChooseEndlessDungeonBuff"
api_version = "101051"
category = "General"
+++

# ChooseEndlessDungeonBuff

Selects an endless dungeon buff based on the specified bucket type.

## Signature

```lua
ChooseEndlessDungeonBuff(*[EndlessDungeonBuffBucketType|#EndlessDungeonBuffBucketType]* _bucketType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bucketType | [EndlessDungeonBuffBucketType](#EndlessDungeonBuffBucketType) | The bucket type of the buff control to select. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local buffControl = GetControl("MyPanel", "MyBuff")
ChooseEndlessDungeonBuff(buffControl.bucketType)
