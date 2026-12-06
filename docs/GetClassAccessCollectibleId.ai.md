+++
title = "GetClassAccessCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetClassAccessCollectibleId

Returns the collectible ID required to access a specific class skill line.

## Signature

```lua
GetClassAccessCollectibleId(classId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Example

```lua
local collectibleId = GetClassAccessCollectibleId(self.classId)
