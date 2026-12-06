+++
title = "GetSkyshardDiscoveryStatus"
api_version = "101051"
category = "General"
+++

# GetSkyshardDiscoveryStatus

Retrieves the discovery status of a specific skyshard.

## Signature

```lua
GetSkyshardDiscoveryStatus(*integer* _skyshardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardDiscoveryStatus | [SkyshardDiscoveryStatus](#SkyshardDiscoveryStatus) | The discovery status of the skyshard. |

## Example

```lua
local skyshardDiscoveryStatus = GetSkyshardDiscoveryStatus(12345)
local statusString = GetString("SI_SKYSHARDDISCOVERYSTATUS", skyshardDiscoveryStatus)
