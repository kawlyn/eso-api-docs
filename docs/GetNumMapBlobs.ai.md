+++
title = "GetNumMapBlobs"
api_version = "101051"
category = "General"
+++

# GetNumMapBlobs

Returns the total number of map blobs currently available.

## Signature

```lua
GetNumMapBlobs()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBlobs | integer | The number of map blobs. |

## Example

```lua
for blobIndex = 1, GetNumMapBlobs() do
    -- Iterate through map blobs
end
