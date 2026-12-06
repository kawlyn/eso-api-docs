+++
title = "GetCursorCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCursorCollectibleId

Returns the collectible ID of the item currently held by the cursor.

## Signature

```lua
GetCursorCollectibleId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer:nilable | The collectible ID of the item currently held by the cursor, or nil if no collectible is held. |

## Example

```lua
local collectibleId = GetCursorCollectibleId()
