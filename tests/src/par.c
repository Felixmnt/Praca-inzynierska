 #include <espeak-ng/speak_lib.h>
 
 espeak_AUDIO_OUTPUT output = AUDIO_OUTPUT_SYNCH_PLAYBACK;
 char *path = NULL;
 void* user_data;
 unsigned int *identifier;
 int conf=0;


int SynthCallack(short wav,int numsampl,espeak_EVENT* synthCalllback){


  if(){

  }



}


 int main(int argc, char* argv[]) {
   char voicename[] = {"Polish"}; // Set voice by its name
   char text[] = {"Hello world!"};
   int buflength = 500, options = espeakINITIALIZE_PHONEME_EVENTS|espeakINITIALIZE_PHONEME_IPA   ;
   unsigned int position = 0, position_type = 0, end_position = 0, flags = espeakCHARS_AUTO;
   espeak_Initialize(output, buflength, path, options);
   espeak_SetVoiceByName(voicename);
   printf("Saying  '%s'...\n", text);
   //char out[]=espeak_TextToPhonemes(*text,espeakCHARS_WCHAR,0x001);
   espeak_EVENT a;

   espeak_SetSynthCallback(*SynthCallack);


  espeak_Terminate();
   //espeak_Synth(text, buflength, position, position_type, end_position, flags, identifier, user_data);
   printf("Done\n");
   return 0;
 }
