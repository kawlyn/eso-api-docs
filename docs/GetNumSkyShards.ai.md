+++
title = "GetNumSkyShards"
api_version = "101051"
category = "General"
+++

# GetNumSkyShards

Returns the total number of Sky Shards collected by the player.

## Signature

```lua
GetNumSkyShards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numShards | integer | The total number of Sky Shards collected by the player. |

## Example

```lua
local skyShards = GetNumSkyShards()
print("Sky shards collected: " .. skyShards)
