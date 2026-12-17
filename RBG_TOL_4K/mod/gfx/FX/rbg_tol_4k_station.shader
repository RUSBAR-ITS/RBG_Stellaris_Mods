Includes =
{
	"constants.fxh"
	"buttonstate.fxh"
	"utils.fxh"
}

PixelShader =
{
	Samplers =
	{
		MapTexture =
		{
			Index = 0
			MagFilter = "Linear"
			MinFilter = "Linear"
			MipFilter = "None"
			AddressU = "Clamp"
			AddressV = "Clamp"
		}
	}
}

VertexStruct RBG_TOL_4K_ICON
{
	float4 position : PDX_POSITION;
	float2 uv : TEXCOORD0;
};

VertexShader =
{
	MainCode RBG_TOL_4K_Vertex
		ConstantBuffers = { Common }
	[[
		RBG_TOL_4K_ICON main(const VS_INPUT v)
		{
			RBG_TOL_4K_ICON result;
			result.position = mul(WorldViewProjectionMatrix, float4(v.vPosition.xyz, 1.0));
			result.uv = v.vTexCoord + Offset;
			return result;
		}
	]]
}

PixelShader =
{
	MainCode RBG_TOL_4K_Pixel
		ConstantBuffers = { Common }
	[[
		float4 main(RBG_TOL_4K_ICON v) : PDX_COLOR
		{
			// Proper 4K UI: starbase_outliner.dds at GUI scale 0.65.
			float2 frameSize = float2(59.0, 67.0);
			float2 sheet = float2(16.0, 1.0);
			float2 uv = v.uv * sheet;
			float frame = clamp(floor(uv.x), 0.0, sheet.x - 1.0);
			float2 origin = float2(frame, 0.0);

			// Source centre in pixels and inverse zoom. Frame indices start at zero.
			float3 framing = float3(29.5, 33.5, 0.43875000);
			if (frame == 1.0) framing = float3(29.5, 33.5, 0.81250000);
			if (frame == 2.0) framing = float3(29.5, 33.5, 0.81250000);
			if (frame == 3.0) framing = float3(29.5, 33.5, 0.84861111);
			if (frame == 4.0) framing = float3(29.5, 33.5, 0.84861111);
			if (frame == 5.0) framing = float3(28.0, 34.0, 0.81250000);
			if (frame == 6.0) framing = float3(29.5, 33.5, 0.88472222);
			if (frame == 7.0) framing = float3(29.5, 32.0, 0.83055556);
			if (frame == 8.0) framing = float3(29.5, 33.5, 0.89655172);
			if (frame == 9.0) framing = float3(30.0, 33.5, 1.02916667);
			if (frame == 10.0) framing = float3(29.5, 34.5, 1.06527778);
			if (frame == 11.0) framing = float3(29.5, 35.5, 1.08877722);
			if (frame == 12.0) framing = float3(29.5, 33.5, 0.88472222);
			// Frames 13 and 15 omit the detached edge bleed from frame 14.
			if (frame == 13.0) framing = float3(28.5, 33.0, 0.90657895);
			if (frame == 14.0) framing = float3(29.5, 33.5, 1.06527778);
			if (frame == 15.0) framing = float3(28.0, 34.5, 0.76470588);

			float2 source = framing.xy + (uv - origin - 0.5) * frameSize * framing.z;
			// Keep linear filtering inside this frame, including art touching the edge.
			float2 samplePos = clamp(source, float2(0.5, 0.5), frameSize - 0.5);
			float4 icon = tex2D(MapTexture, (origin + samplePos / frameSize) / sheet);
			if (source.x < 0.0 || source.y < 0.0 || source.x >= frameSize.x || source.y >= frameSize.y)
				icon.a = 0.0;
#ifdef DISABLED
			icon.rgb = GreyOutLuminosity(icon.rgb, GREY_OUT_GREYNESS, GREY_OUT_BRIGHTNESS);
#endif
			return icon * Color;
		}
	]]
}

BlendState BlendState
{
	BlendEnable = yes
	SourceBlend = "src_alpha"
	DestBlend = "inv_src_alpha"
}

Effect Up
{
	VertexShader = "RBG_TOL_4K_Vertex"
	PixelShader = "RBG_TOL_4K_Pixel"
}

Effect Down
{
	VertexShader = "RBG_TOL_4K_Vertex"
	PixelShader = "RBG_TOL_4K_Pixel"
}

Effect Over
{
	VertexShader = "RBG_TOL_4K_Vertex"
	PixelShader = "RBG_TOL_4K_Pixel"
}

Effect Disable
{
	VertexShader = "RBG_TOL_4K_Vertex"
	PixelShader = "RBG_TOL_4K_Pixel"
	Defines = { "DISABLED" }
}
