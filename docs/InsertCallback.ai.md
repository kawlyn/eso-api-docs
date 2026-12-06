+++
title = "InsertCallback"
api_version = "101051"
category = "General"
+++

# InsertCallback

Inserts a callback function into a timeline to be executed at a specific offset time.

## Signature

```lua
InsertCallback(function functionRef, integer offset)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| functionRef | function | The callback function to execute. |
| offset | integer | The time offset (in seconds) at which to execute the callback. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| functionRefRet | function | The functionRef parameter passed in. |

## Example

```lua
timeline:InsertCallback(function(timeline) timeline:Stop(); end, 1.0)
