#include <metal_stdlib>
using namespace metal;

struct Camera{
    float viewWidth;
    float viewHeight;
    uint width;
    uint height;
    float3 cam_pos;
};

inline float smin(float a, float b, float k)
{
    float h = max(k - fabs(a - b), 0.0f) / k;
    return min(b, a) - h*h*h*k*(1/6.0f);
}

inline float sdf(float3 p)
{
    float d1 = length(p - float3(0.0f, -2.0f, 10.0f)) - 2.0f;
    float d2 = length(p - float3(0.0f, 2.0f, 10.0f)) - 2.0f;
    return smin(d1, d2, 1.0f);
}

kernel void raymarch(
    device uchar *outImg [[ buffer(0) ]],
    constant Camera& C [[ buffer(1) ]],
    uint2 tid [[ thread_position_in_grid ]]
)
{
    if (tid.x >= C.width || tid.y >= C.height) return;
    float x = ((float)tid.x / (float)C.width)  * C.viewWidth  - (C.viewWidth * 0.5f);
    float y = ((float)tid.y / (float)C.height) * C.viewHeight - (C.viewHeight * 0.5f);
    float3 start = C.cam_pos;
    float3 end   = float3(x, y, 1.0f);

    float3 dir = normalize(end - start);

    const float eps = 0.001f;
    // start marching from the ray origin (camera) to march into the scene
    // instead of beginning at the world origin which sends rays the wrong way.
    float3 p = start + dir * eps;
    bool hit = false;

    for (uint i = 0u; i < 100u; i++)
    {
        float d = sdf(p);
        if (d < eps) {hit = true; break;}
        p += d * dir;
    }

    uchar intensity = 0;
    if (hit) intensity = 255;

    outImg[tid.y * C.width + tid.x] = intensity;
};